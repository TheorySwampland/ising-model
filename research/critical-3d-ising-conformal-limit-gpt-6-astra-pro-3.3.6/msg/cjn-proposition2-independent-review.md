# Independent review of the restricted-partition source audit

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. Reviewer: coordinator. **PASS for the explicit counterexample to Proposition 2(43) as written in the fixed primary version, and for its limited implication for the unit's proof intake. No counterexample to Proposition 1 or Theorem 1 is certified.**

The endpoint contributor independently reconstructed the subdivision counterexample before the prior source below was found. The coordinator did not supply its construction and independently checked the primary definitions, all finite partitions and the failed induction-domain condition after receiving the completed example. The query contributor separately implemented one predetermined exact enumeration. These are reconstruction, analytic review and a directed computational certificate, respectively; the counterexample is an already published result and is not claimed as a new discovery of this unit.

After the initial review freeze 470225d6140bdf092ca6c9a4470dead3d31609034cc60482e43bf813e1466a10, the query contributor located Noam Borgnia, Jui-Hui Chung and Jacob Shapiro, [Comparing the Lee–Yang gap with the mass gap in the sub-critical planar Ising model, arXiv:2609.25348v1, 21 September 2026](https://arxiv.org/html/2609.25348v1), Appendix A. The coordinator directly read that appendix, equations (A.1)–(A.7) and the intervening argument. Its (A.1)–(A.3) give the same subdivision construction, zero-current distinguished edge, exact sign and induction-domain failure. Credit belongs to that prior source. The present manual reconstruction and exact certificate independently confirm its stated auxiliary-lemma issue. No other theorem in that new paper is adopted by this review. This provenance correction changes no graph, count or mathematical verdict.

## 1. Fixed object and source

The reviewed [external-input audit](source-cumulant-thermal-decomposition-review.md) has SHA-256 f4bba655a8af3998e0ce95cb92c508af43839e27bbc7dc0d3046bb73acd4b237 at this freeze. Its current status explicitly withholds certification of the unit's thermal-decomposition manuscript and of unconditional constants 2304 and 2496.

The primary source is Camia, Jiang and Newman, [Monotonicity of Ursell functions in the Ising model, arXiv:2207.12247v2](https://arxiv.org/pdf/2207.12247v2), dated 7 March 2023. The coordinator directly read Section 3.1, equations (38)–(40), Proposition 2, equations (41)–(43), Remark 3, equations (44)–(45), and the induction at (50)–(56), in addition to the earlier primary current and cumulant derivation. Printed page 8 contains (43); printed page 10 contains (56). No secondary summary is the source of the definitions used here.

The relevant distinctions are essential. A graph underlying a current may contain an edge with zero current. The associated multigraph has only current edges, labelled separately. A partition has k+1 subgraphs, with ordered vacuum slots and with the special nonconnection condition on the distinguished source slot and the first vacuum slot. For k=2 these conventions introduce no additional permutation factor in the enumeration below.

## 2. Every hypothesis and the complete enumeration

Take distinct vertices u,v,a,b,c,z,w, k=2 and source set S={u,a,b,c}. The original graph contains uv and the seven edges

\[
ua,\ ub,\ vc,\ uz,\ zv,\ uw,\ wv.
\]

The current is one on the seven listed edges and zero on uv. Its odd vertices are a,b,c,v, exactly \(S\triangle\{u,v\}\). The distinguished vertex v is not in S. The source labels are distinct. The two prescribed separation pairs are \(\{uz,ua\}\) and \(\{uw,ub\}\). Their edges are neither loops nor direct uv edges. This checks all of the written hypotheses of (43), including the otherwise easy-to-miss requirement uv in the original graph.

At z and w, all prescribed subgraph boundaries are even and the total degree is two. Therefore each path \(P_z=(uz,zv)\) and \(P_w=(uw,wv)\) is monochromatic. No admissible partition may put either entire path into the distinguished source slot or the first vacuum slot, since their union would then connect u to v.

For n=1, the distinguished slot is \(\Gamma_1\), the tested vacuum slot is \(\Gamma_2\), and both paths must lie in \(\Gamma_3\). The three pendant edges must lie in \(\Gamma_1\), by parity at a,b,c. Their boundary is a,b,c,v as required. This is one partition, with weight +1, and it satisfies both separation pairs.

For n=2, the distinguished slot is \(\Gamma_2\), the tested vacuum slot is \(\Gamma_3\), and both paths must lie in \(\Gamma_1\). The distinguished source pair Q has six possible values:

| Q | Consequence |
|---|---|
| \(\{u,a\},\{u,b\},\{a,b\}\) | Impossible: Q lacks c, so vc is forced into \(\Gamma_1\), whereas its parity at v must be even. The two paths contribute even degree there. |
| \(\{u,c\}\) | \(\Gamma_1\) contains ua,ub and both paths; \(\Gamma_2\) contains vc. Both separation pairs fail. |
| \(\{a,c\}\) | \(\Gamma_1\) contains ub and both paths; \(\Gamma_2\) contains ua,vc. The second separation pair fails. |
| \(\{b,c\}\) | \(\Gamma_1\) contains ua and both paths; \(\Gamma_2\) contains ub,vc. The first separation pair fails. |

In all three possible n=2 cases the last vacuum slot is empty. Each has weight \((-1)^{2-1}(2-1)!=-1\). The table exhausts all possible source partitions and all edge placements. In particular there is no missed permutation of the two vacuum slots at n=1: moving the two paths from \(\Gamma_3\) to \(\Gamma_2\) violates the nonconnection condition.

It follows exactly that

\[
R_{\rm unrestricted}=1-3=-2,\qquad
R_{\rm restricted}=1,\qquad
(-1)^{k-1}R_{\rm restricted}=-1.
\]

The restricted assertion fails; the unrestricted assertion has the correct sign on this example.

## 3. Directed computational certificate

The coordinator read the complete [query certificate](../check/query_cjn_subdivision_certificate.py) before replaying it once. It considers only the stated five-edge graph from the source remark and its predetermined seven-edge subdivision. It enumerates the three subgraph colours of each labelled edge, tests all boundary conditions and the exact nonconnection event, and applies the two separation pairs. It also checks that contraction is a bijection between the complete unrestricted partition sets and that every subdivided path is monochromatic.

The certificate renames c,z,w as d,z1,z2. This is a graph isomorphism, not a different example. Its source set, zero-current distinguished edge convention and slot numbering agree with the analytic enumeration above. For k=2, the code's two branches exhaust n=1,2; it does not purport to implement general k.

The single replay returned n=1 count 1 and n=2 count 3 for each unrestricted graph, and counts 1 and 0 for each restricted graph. The exact integer totals are -2 and +1. Its saved [JSON certificate](../check/query_cjn_subdivision_certificate.json) agrees. The computation supports the manual proof; the proof does not require numerical approximation or a search over graph families.

At the replayed freeze:

- Certificate SHA-256: b94c8bccb43d80e8cf3720ba4745669a8fff33634305ebcea05b453aae7da4c1.
- Output SHA-256: cdef92ee99f501fe94fe5b04f321939939c7892eede797423797b64c291a6d23.

## 4. The induction issue and its precise consequence

Equation (55) splits a restricted sum according to whether two incident edges have the same colour. In the same-colour term, equation (51) replaces them by one edge. Applying this to uz,zv transports the restriction \(\{uz,ua\}\) to a restriction involving a direct uv edge. The latter is explicitly outside the induction hypothesis in (43). This is a legal choice of smoothing in the claimed restricted induction: z is neither distinguished endpoint, and the pair \(\{uz,zv\}\) is not one of the existing separation pairs.

The same problem occurs for the other subdivided path. Hence the universal appeal to the induction hypothesis in (56) does not cover this branch. The resulting forbidden example is consistent with Remark 3's own warning. The failure is not merely a missing justification of a true overgeneralized lemma: the proposed restricted statement itself has the wrong sign on the example above.

This leaves open the possibility that the unrestricted theorem has another proof, or that the restricted recursion needed for the unrestricted theorem can be repaired using a smaller class with additional retained information. No such repair is proved by this review. The nonconnection restrictions make a direct appeal to the unrestricted statement insufficient for the failed intermediate branch.

The appropriate intake decision is to withhold adoption of this supplied proof as a completed proof of the needed thermal monotonicity. A result explicitly conditional on the monotonicity statement remains a valid conditional result if its new argument passes a separate review. A separate classical proof of the sixth-Ursell sign may also be sufficient for a one-sided tensor estimate. Neither route requires declaring the external main theorem false.

**Final verdict:** the endpoint's exact auxiliary-lemma counterexample, the specified source location and the limited BLOCKED intake status pass independent review. The unit's main critical Ising target, the external main monotonicity theorem and the new thermal tensor bound are not refuted by this certificate.

After the priority correction, the coordinator read the endpoint audit's complete changed source/status passages at canonical SHA-256 d9f3e4eb6eec17dbbe9d01e3868ae3aa1a88f1400d9d88784db0ad7e63e74120 and the complete [query source note](cjn-ursell-source-note.md) at source-attributed freeze 654914b958ff4d39398558400f52aaf884265760eaa6ff48732a70b29133097e. Both preserve the same graph, partition proof and restricted scope checked above. The query note's labelling agrees with the exact certificate. The new BCS source is correctly credited, and no formula or sign verdict changed. This is a final provenance and consistency check of the same result, not another independent discovery or a repeated computational test.

The query note's final review-status sentence was subsequently read and verified as the sole change, yielding canonical SHA-256 49704c79ab3396d4af335786190719d2f03b37763573827b777fb44d11b8269a. Its source-attributed mathematical content and certificate remain unchanged.
