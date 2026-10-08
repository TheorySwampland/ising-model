# External-input audit for the source cumulant thermal decomposition

Unit: Ising 3.3.6. Reviewer: endpoint-bridge contributor. **Current status: the external proof audit is blocked by the explicit restricted-partition counterexample below. This record does not certify the unit's separate thermal-decomposition manuscript.**

This audit concerns the primary input only. The reviewer has not participated in the coordinator/query contributors' new thermal-decomposition development. The requested new-manuscript review is recorded separately in [thermal-decomposition-manuscript-review.md](thermal-decomposition-manuscript-review.md). Neither the constants 2304 and 2496 nor the new migration formulas are certified by the present source audit.

**Priority correction.** After the initial audit was saved at SHA-256 f4bba655a8af3998e0ce95cb92c508af43839e27bbc7dc0d3046bb73acd4b237, the query contributor located Noam Borgnia, Jui-Hui Chung and Jacob Shapiro, *Comparing the Lee–Yang gap with the mass gap in the sub-critical planar Ising model*, [arXiv:2609.25348v1, 21 September 2026](https://arxiv.org/html/2609.25348v1). The reviewer then directly opened and read Appendix A. Its equations (A.1)–(A.3) give the same seven-edge subdivision counterexample, including the underlying zero-current edge, the restricted sum 1, the unrestricted sum -2, and the failure of the induction at CJN equation (56). Thus the present audit is an independent reconstruction and verification of an already public obstruction, not an original discovery. The mathematical calculation below is unchanged.

The coordinator separately completed the [independent counterexample review](cjn-proposition2-independent-review.md), including exact slot conventions and the zero-current distinguished edge; its prior-corrected SHA-256 is a3075e99e4f45e4f1589615b3de5cdc2b9d1e6424c32f4d47edf44da7dde7ef5. This confirms the audit example, not a disproof of the Ursell monotonicity theorem.

## 1. Fixed primary source and exact claimed scope

Federico Camia, Jianping Jiang and Charles M. Newman, *Monotonicity of Ursell functions in the Ising model*, [arXiv:2207.12247v2, 7 March 2023](https://arxiv.org/abs/2207.12247v2), [fixed PDF](https://arxiv.org/pdf/2207.12247v2), [fixed HTML](https://arxiv.org/html/2207.12247v2). The version page identifies v2 as the latest listed revision at the time of this audit. The primary journal link is [DOI 10.1007/s00220-023-04693-x](https://doi.org/10.1007/s00220-023-04693-x); direct retrieval of that target failed in the present tool session.

Theorem 1 concerns a finite zero-field Ising model with nonnegative pair couplings. It explicitly allows repeated observation labels and states that \((-1)^{k-1}\partial_{J_e}u_{2k}\ge0\). Thus its \(k=2\) and \(k=3\) specializations would give respectively \(\partial_{J_e}u_4\le0\) and \(\partial_{J_e}u_6\ge0\). This is the stated theorem, not an assertion that the review below validates its supplied proof.

The review read the relevant setup, the complete current derivation in Section 2, the partition definitions and reductions in Section 3, and the repeated-label and edge-subdivision steps in Section 4. It did not infer the proof from the abstract. The following exact issue prevents a full-proof PASS.

## 2. A seven-edge counterexample to Proposition 2, equation (43)

All page numbers here are printed PDF pages, not zero-based viewer indices. Proposition 2 and its restrictions appear on printed page 8, equations (41)–(43). The definitions of graph partitions and their weights precede it in Section 3.1, equations (38)–(40).

Set \(k=2\). Take seven distinct vertices
\[
u,\ v,\ a,\ b,\ c,\ z,\ w,
\]
with observation-source set
\[
S=\{u,a,b,c\},\qquad u_0=u,\quad v_0=v.
\]
Let the underlying finite graph contain the edge \(uv\) and also the seven edges
\[
ua,\ ub,\ vc,\ uz,\ zv,\ uw,\ wv.
\]
Give the current \(m\) value one on these seven edges and zero on \(uv\). Its associated labelled multigraph \(\mathcal G\) is in fact simple, and
\[
\partial m=\{a,b,c,v\}=S\mathbin{\triangle}\{u,v\}.
\]
In particular \(v\notin S\), as required by Proposition 2.

Impose the two separation restrictions
\[
\{uz,ua\},\qquad \{uw,ub\}.
\tag{E1}
\]
Each restriction requires its two edges to belong to different subgraphs. None of these edges is \(uv\), and none is a self-loop. Thus all the written hypotheses of equation (43) hold.

The vertices \(z,w\) are absent from every prescribed source boundary. In every admissible partition, each subgraph must therefore have even degree at each of \(z,w\). Since each has total degree two, the edges \(uz,zv\) must lie in the same subgraph, and likewise \(uw,wv\). Write
\[
P_z=\{uz,zv\},\qquad P_w=\{uw,wv\}.
\]
Contracting these monochromatic paths to separate labelled \(uv\) edges preserves all boundaries, the special nonconnection condition, the partition count \(n(\mathscr T)\), and its sign/factorial weight. It gives precisely the graph in the paper's own Remark 3, equations (44)–(45), but the constraints (E1) satisfy the restrictions of (43) before contraction.

Here is also a complete direct enumeration under the paper's definition, so the conclusion does not rely on accepting that remark's count. Since \(|S|=4\), the number \(n(\mathscr T)\) of source blocks is one or two. The three subgraphs \(\Gamma_1,\Gamma_2,\Gamma_3\) are indexed exactly as in Section 3.1; the last source block is the distinguished block \(Q\).

| \(n(\mathscr T)\) and distinguished block \(Q\) | Edges of \(\Gamma_1\) | Edges of \(\Gamma_2\) | Edges of \(\Gamma_3\) | Restrictions (E1) |
|---|---|---|---|---|
| \(1,\ Q=S\) | \(ua,ub,vc\) | none | \(P_z,P_w\) | both satisfied |
| \(2,\ Q=\{u,c\}\) | \(ua,ub,P_z,P_w\) | \(vc\) | none | both violated |
| \(2,\ Q=\{a,c\}\) | \(ub,P_z,P_w\) | \(ua,vc\) | none | second violated |
| \(2,\ Q=\{b,c\}\) | \(ua,P_z,P_w\) | \(ub,vc\) | none | first violated |

To see that the table is exhaustive, first note that the distinguished plus first vacuum subgraphs must not connect \(u\) to \(v\). Neither monochromatic path may belong to either of those subgraphs. For \(n=1\), both paths must therefore be in \(\Gamma_3\), and all three pendant edges must be in \(\Gamma_1\) by their source leaves. For \(n=2\), both paths must be in \(\Gamma_1\). Parity at \(v\) then forces \(vc\in\Gamma_2\), so \(c\in Q\); its partner is exactly one of \(u,a,b\). The remaining leaf parities determine every edge assignment in the three rows.

Only the first row survives (E1). Its weight is \((-1)^{1-1}(1-1)!=1\). Hence
\[
R(\mathcal G;\{uz,ua\},\{uw,ub\})=1,
\qquad
(-1)^{k-1}R=-1<0.
\tag{E2}
\]
This contradicts the restricted assertion (43) as written. It is an exact finite partition count, with no numerical approximation or simulation.

For comparison, the unrestricted sum on this same graph is \(1-3=-2\), so its signed value is positive. The example therefore **does not** contradict the unrestricted Proposition 1, the unrestricted part (42), or Theorem 1 itself.

## 3. Where the supplied induction loses its hypotheses

Printed page 10, equations (55)–(56), splits a restricted partition sum into a branch where two incident edges have the same subgraph and another branch imposing a new separation constraint. In the same-subgraph branch, the two edges are replaced by one edge joining their other endpoints. Existing restrictions involving one of the old edges must be transported to this new edge.

Those transported constraints need not retain the hypotheses of (43): smoothing \(uz,zv\) in the example above creates a directly constrained \(uv\) edge. Smoothing \(uw,wv\) does the same for the other restriction. The resulting restricted graph is the forbidden configuration already exhibited in Remark 3. Thus the invocation of the induction hypothesis in (56) is not justified for the full asserted restricted family.

The counterexample is stronger than merely observing that a proof step was omitted: it shows that this auxiliary restricted statement cannot hold under its written assumptions. A repaired proof of the unrestricted theorem might use a smaller invariant family of restrictions or an entirely different argument, but no such repair has been supplied or certified here.

Section 3.3's values on the special unrestricted graphs, including \(R(\mathcal H_2)=-2\), are compatible with this issue. Correct base values do not restore the unrestricted-to-restricted induction once the larger restricted statement is false.

## 4. Other source-scope points checked

The current representation and its normalization in Section 2 are appropriate for zero-field finite Ising spins. Differentiating a moment with respect to one bond produces its covariance with that bond spin product; the switching step rewrites this covariance using a nonconnection indicator. Padding with vacuum currents yields the common \((Z/2^{|V|})^{k+1}\) normalization. The multinomial coefficients count assignments of labelled current edges. The finite graph-partition dictionary therefore applies directly to the counterexample above.

The endpoint subdivision in Section 4, Lemma 8, uses the effective coupling relation \(\cosh(2\widehat\beta)=e^{2\beta}\). Summing the new spin reproduces the original edge law up to a common constant, and \(\widehat\beta\) increases with \(\beta>0\). At \(\beta=0\), derivative conclusions require a continuity argument rather than treating \(d\widehat\beta/d\beta\) as finite. This finite-model endpoint can be addressed separately, but it does not repair Section 3's restricted-sign issue.

The repeated-label statement in Theorem 1 is explicit. Two caveats in the accompanying prose must not be imported literally:

- At zero coupling, an Ursell function vanishes if the observation list meets more than one independent-spin group. It need not vanish if every label is the same. For a single symmetric Ising spin, \(u_2=1\), \(u_4=-2\), and \(u_6=16\). Thus the blanket zero-coupling phrase in Remark 1 and its later reuse need this qualification.
- The duplicate-variable identity of Lemma 9 uses the Ising relation \(\sigma^2=1\); it is not an identity for arbitrary random variables merely because two arguments are the same. For Ising spins it follows by differentiating the tilted identity \(\partial_h^2\log Z=1-(\partial_h\log Z)^2\) in the remaining formal labels. Odd factors vanish at zero field. This explains the sign convention and repeated-position counting without extending the statement to arbitrary laws.

Neither caveat by itself is a counterexample to Theorem 1. The restricted-partition failure in (E2) is the substantive obstacle to certifying the supplied proof.

## 5. Consequence for the unit and retrieval boundary

The new unit manuscript's dependence on Theorem 1 must remain explicitly conditional or otherwise use an independently established replacement until the needed external proof is repaired or another primary proof is audited. This record does not assert that the published Ursell monotonicity theorem is false, and it does not refute any proposed numerical constant in a conditional migration theorem.

A first bounded primary retrieval checked the fixed arXiv version and its version history, and searched for a correction associated with the paper. That initial window did not find a usable correction, and the primary publisher target could not be retrieved. A subsequent stronger search by the query contributor did locate the already public Borgnia–Chung–Shapiro Appendix A identified above. Direct inspection confirms that it records this exact obstruction and treats Ursell monotonicity as an additional assumption for its shorter argument; it does not supply a repair of the disputed auxiliary induction. This updated retrieval record makes no claim that no correction or alternate proof exists.

The separate thermal-decomposition manuscript explicitly isolates its sign and monotonicity assumptions. Its own [mathematical review](thermal-decomposition-manuscript-review.md) assesses those conditional deductions; a PASS for that correctly scoped manuscript would not repair or remove the external-input obstruction recorded here.
