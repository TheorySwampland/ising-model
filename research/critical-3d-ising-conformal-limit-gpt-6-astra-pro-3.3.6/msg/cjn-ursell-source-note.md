# CJN source audit: a subdivided counterexample to the restricted proposition

Unit: Ising 3.3.6. Status: independently reconstructed finite counterexample to the **written restricted statement**, not a counterexample to the unrestricted current coefficient or to Ursell monotonicity.

Within this team, the proposed subdivision was first identified by endpoint during its nonparticipant source review. Query then independently checked the partition definition, every admissible partition, the subdivision bijection, and the induction dependency. After saving the initial note, Query found that the same counterexample was already public in the primary source cited below. This is therefore an independent reconstruction and audit of an existing obstruction, not a new counterexample claim. The attached exact certificate is a second implementation of this fixed example, not a graph search. Root has completed the independent review and consistency check of this note; see the [review record](cjn-proposition2-independent-review.md). Root and query jointly developed the tentative source-tensor application, so this source audit must not be represented as an independent review of that application.

## Source and dependency inspected

Primary source: F. Camia, J. Jiang, C. M. Newman, [*Monotonicity of Ursell functions in the Ising model*, arXiv:2207.12247v2, 7 March 2023](https://arxiv.org/pdf/2207.12247v2).

Theorem 1 concerns coupling derivatives of zero-field ferromagnetic Ising Ursells, allowing repeated arguments. Section 2, Lemmas 2–3, gives the current expansion and its coefficients. Section 3 defines graph partitions in (38)–(40), states unrestricted Proposition 1, and reduces it through Proposition 2. Its (43) additionally asserts the alternating sign for arbitrary separation constraints avoiding direct derivative edges and loops. Remark 3 gives an excluded constrained example. The contraction step is (55)–(56); the terminal graph analysis continues through Lemmas 4–7. Section 4 handles derivative endpoints and repeated arguments through Lemmas 8–9 and Claim 3.

Query read this chain, including Section 3's contraction and special-graph arguments, rather than inferring the theorem from its abstract or skipping the combinatorial section. This note audits the specific restricted assertion and its use; it is not a complete independent proof of the main theorem.

Prior public counterexample: N. Borgnia, J.-H. Chung, J. Shapiro, [*Comparing the Lee–Yang gap with the mass gap in the sub-critical planar Ising model*, arXiv:2609.25348v1, 21 September 2026, Appendix A](https://arxiv.org/html/2609.25348v1#A1). Query opened this original text after saving the first version of the present note. Its (A.1)–(A.3) gives the identical seven-edge graph, zero current on the derivative edge, restricted and unrestricted counts, and the contraction-domain failure. It likewise distinguishes the auxiliary counterexample from a disproof of the main theorem; its subsequent shorter argument is explicitly conditional on monotonicity. The proof and certificate below were completed before this retrieval and agree with that prior result. The initial note hash was c5006f5e151881b5024becf24cc9d4a4637a58286a57a289b239084bc2305b0c; this update adds source attribution and adjusts the discovery claim, without changing the mathematics or certificate.

## Exact finite setup

Take four distinct argument vertices
\[
S=\{u,a,b,d\},
\qquad u_0=u,\quad v_0=v\notin S,\quad k=2.
\tag{CS1}
\]
Add two further distinct vertices \(z_1,z_2\), neither an argument nor a derivative endpoint. Define the seven labeled current edges, in order, as
\[
e_0=ua,\ e_1=ub,\ e_2=dv,\ e_3=uz_1,\ e_4=z_1v,\
e_5=uz_2,\ e_6=z_2v.
\tag{CS2}
\]
The underlying simple graph contains these seven edges **and** \(uv\). Set the current equal to one on (CS2), and zero on \(uv\). Therefore the underlying graph has the required derivative edge even though its associated current multigraph has no direct \(uv\) edge. Its odd-degree set is
\[
\partial\mathcal G=\{a,b,d,v\}=S\triangle\{u,v\}.
\tag{CS3}
\]
This checks the original-graph/current-graph distinction in the proposition.

Impose the two different-color constraints
\[
\operatorname{col}(e_3)\ne\operatorname{col}(e_0),
\qquad
\operatorname{col}(e_5)\ne\operatorname{col}(e_1).
\tag{CS4}
\]
Every constrained edge is non-loop and is not a direct \(uv\) edge. Thus these are within the written scope of (43).

For clarity, the following proof uses colors \(0,1,2\) for \(\Gamma_1,\Gamma_2,\Gamma_3\). There are only two possible numbers of source blocks.

* If \(n(T)=1\), color 0 has boundary \(S\triangle\{u,v\}\), colors 1 and 2 have empty boundary, and \(u,v\) are disconnected in colors 0 and 1. Its signed coefficient is \(+1\).
* If \(n(T)=2\), color 0 has boundary a two-element subset \(A\subset S\), color 1 has boundary \((S\setminus A)\triangle\{u,v\}\), color 2 has empty boundary, and \(u,v\) are disconnected in colors 1 and 2. Its signed coefficient is \(-1\).

There is no factorial ambiguity at \(k=2\): \((n-1)!=1\) in both cases. In the two-block case there is only one undistinguished source block, so no permutation quotient remains. The two vacuum colors in the one-block case retain their specified order. The derivative block is identifiable because its boundary contains \(v\), whereas ordinary source blocks do not.

## Subdivision preserves the complete partition set

At \(z_r\), every color must have even degree: \(z_r\) belongs to none of the allowed boundary sets. Since \(z_r\) has exactly two incident edges, those two edges must have the same color. Consequently each path
\[
u-z_r-v
\]
is monochromatic in every admissible partition.

Contracting each such path to a labeled \(uv\) edge therefore defines a bijection with partitions of the five-edge labeled multigraph
\[
ua,\ ub,\ dv,\ uv^{(1)},\ uv^{(2)}.
\tag{CS5}
\]
The inverse subdivides each labeled parallel edge and keeps its color. The bijection preserves every color's source boundary, \(n(T)\), ordered vacuum colors, and the required disconnection event. It also carries (CS4) exactly to the corresponding separation constraints between \(uv^{(1)}\) and \(ua\), and between \(uv^{(2)}\) and \(ub\).

The contraction is an argument about this particular finite example; it does not assume the disputed sign proposition.

## Exhaustive hand count

For \(n(T)=1\), the degree-one vertices \(a,b,d\) force all three argument edges \(ua,ub,dv\) to color 0. Parity at \(u\) then forces the two monochromatic paths to have the same color. Either path in color 0 or 1 would connect \(u\) to \(v\) in the forbidden union. Thus both paths have color 2. This gives exactly
\[
(0,0,0,2,2,2,2).
\tag{CS6}
\]
It satisfies both constraints and contributes \(+1\).

For \(n(T)=2\), any path of color 1 or 2 would violate disconnection in those colors, so both paths must have color 0. At \(v\), color 1 must have odd degree. The paths together give even degree, so \(dv\) must have color 1. The edges at \(a,b\) each have color 0 or 1. They cannot both have color 1, since then color 0 would have empty boundary rather than a two-element source block. The other three possibilities are valid. Hence the complete list is
\[
\begin{aligned}
&(0,0,1,0,0,0,0),\\
&(0,1,1,0,0,0,0),\\
&(1,0,1,0,0,0,0).
\end{aligned}
\tag{CS7}
\]
The first two violate the first constraint in (CS4); the third violates the second. Thus none remains.

It follows exactly that
\[
R(\mathcal G)=1-3=-2,\qquad
R(\mathcal G;\mathrm{CS4})=1,\qquad
(-1)^{k-1}R(\mathcal G;\mathrm{CS4})=-1<0.
\tag{CS8}
\]
The unrestricted sign is correct in this same example. The failure concerns only the written restricted assertion.

## Where the induction loses its hypothesis

At \(z_1\), the pair \((uz_1,z_1v)\) is not itself an existing separation constraint, so it is eligible for the same/different split in (55). Parity makes the different-color branch empty. In the same-color branch, contraction replaces this path by a direct \(uv\) edge. But the constraint separating \(uz_1\) from \(ua\) becomes a constraint involving that direct \(uv\) edge. Thus the contracted problem violates the hypothesis used to invoke restricted induction in (56).

This is a concrete failure of preservation of the induction domain, not just a missing explanation. In this example the contraction bijection remains valid and preserves the positive restricted value; it is the sign hypothesis for the contracted constrained graph that is unavailable. Further contraction gives precisely the excluded five-edge configuration.

The unrestricted proof invokes the restricted assertion for its different-color branch. Therefore the argument as written cannot be certified merely by citing the subsequent special-graph lemmas. It is possible that the restrictions actually generated from an initially unrestricted graph form a smaller invariant class admitting another proof. This note establishes neither that repair nor its impossibility.

## Reproducible certificate and narrow scope

The exact certificate is [query_cjn_subdivision_certificate.py](../check/query_cjn_subdivision_certificate.py); its complete partition lists are saved in [query_cjn_subdivision_certificate.json](../check/query_cjn_subdivision_certificate.json). It enumerates only the two predetermined edge sets, with and without their stated restrictions:

| Graph | One-block partitions | Two-block partitions | Signed total |
| --- | ---: | ---: | ---: |
| Five-edge graph, unrestricted | 1 | 3 | -2 |
| Five-edge graph, restricted | 1 | 0 | 1 |
| Subdivided graph, unrestricted | 1 | 3 | -2 |
| Subdivided graph, restricted | 1 | 0 | 1 |

The implementation also checks monochromaticity of both subdivided paths and equality of the complete partition sets under contraction. The manual proof above does not depend on the program.

No physical spin law violating Ursell monotonicity has been constructed here. In particular, neither Proposition 1 nor Theorem 1 is refuted by (CS8). The proposed zero-field source-tensor closure must remain conditional on the necessary derivative sign until an independent valid source or repair is supplied. A separate proof of the sixth-Ursell sign would resolve only that sign input, not automatically the coupling-derivative input.

All graphs here are finite abstract graphs. No critical cubic-lattice conclusion follows from this certificate.
